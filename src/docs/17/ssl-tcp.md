---
title: "18.9. Connexions TCP/IP sécurisées avec SSL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Connexions TCP/IP sécurisées avec SSL</span><div class="supported-versions">Supported Versions: <a href="../18/ssl-tcp.html">18</a> / <strong>17</strong> / <a href="../16/ssl-tcp.html">16</a> / <a href="../15/ssl-tcp.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="encryption-options.html" title="18.8. Options de chiffrement"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 18.8. Options de chiffrement</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ssl-tcp.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="gssapi-enc.html" title="18.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI">18.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 18\.9\. Connexions TCP/IP sécurisées avec SSL { id="SSL-TCP" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ssl-tcp.html#SSL-SETUP">18.9.1. Configuration basique</a></span></dt><dt><span class="sect2"><a href="ssl-tcp.html#SSL-OPENSSL-CONFIG">18.9.2. Configuration d'OpenSSL</a></span></dt><dt><span class="sect2"><a href="ssl-tcp.html#SSL-CLIENT-CERTIFICATES">18.9.3. Utiliser des certificats clients</a></span></dt><dt><span class="sect2"><a href="ssl-tcp.html#SSL-SERVER-FILES">18.9.4. Utilisation des fichiers serveur SSL</a></span></dt><dt><span class="sect2"><a href="ssl-tcp.html#SSL-CERTIFICATE-CREATION">18.9.5. Créer des certificats</a></span></dt></dl></div><a id="id-1.6.5.12.2" class="indexterm"></a><p>
<span class="productname">PostgreSQL</span> dispose d'un support natif pour l'utilisation de
connexions <acronym class="acronym">SSL</acronym> et le chiffrage des communications
client/serveur pour améliorer la sécurité améliorée.
Ceci requiert l'installation
d'<span class="productname">OpenSSL</span> à la fois sur le système client et sur
le système serveur et que ce support soit activé au moment de la
construction de <span class="productname">PostgreSQL</span> (voir le <a class="xref" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Chapitre 17</a>).
</p><p>
   Les termes <acronym class="acronym">SSL</acronym> et <acronym class="acronym">TLS</acronym> sont souvent
   utilisés de façon interchangeable pour signifier une connexion chiffrée
   sécurisée en utilisant un protocole <acronym class="acronym">TLS</acronym>. Les protocoles
   <acronym class="acronym">SSL</acronym> sont les précurseurs des protocoles
   <acronym class="acronym">TLS</acronym>, et le terme <acronym class="acronym">SSL</acronym> est encore
   utilisée pour des connexions chiffrées même si les protocoles
   <acronym class="acronym">SSL</acronym> ne sont plus acceptées.  <acronym class="acronym">SSL</acronym> est
   utilisé de façon interchangeable avec <acronym class="acronym">TLS</acronym> dans
   <span class="productname">PostgreSQL</span>.
  </p></div>

### 18\.9\.1\. Configuration basique { id="SSL-SETUP" }

<div class="pgContent"><p>
Avec <acronym class="acronym">SSL</acronym> intégré à la compilation, le serveur
<span class="productname">PostgreSQL</span> peut être démarré avec
le support des connexions chiffrées utilisant les protocoles
<acronym class="acronym">TLS</acronym> activé en positionnant le paramètre
<a class="xref" href="runtime-config-connection.html#GUC-SSL">ssl</a> à <code class="literal">on</code> dans
<code class="filename">postgresql.conf</code>. Le serveur écoutera les deux types
de connexion, normal et  <acronym class="acronym">SSL</acronym>, sur le même port TCP,
et négociera l'utilisation de <acronym class="acronym">SSL</acronym> avec chaque client.
Par défaut, c'est au choix du client ; voir <a class="xref" href="auth-pg-hba-conf.html" title="20.1. Le fichier pg_hba.conf">Section 20.1</a> pour la configuration du serveur
pour exiger <acronym class="acronym">SSL</acronym> pour tout ou partie des connexions.
</p><p>
Pour démarrer dans le mode <acronym class="acronym">SSL</acronym>, les fichiers contenant le
certificat du serveur et la clé privée doivent exister. Par défaut, ces
fichiers sont nommés respectivement <code class="filename">server.crt</code> et
<code class="filename">server.key</code>, et sont placés dans le répertoire des
données du serveur. D'autres noms et emplacements peuvent être spécifiés
en utilisant les paramètres <a class="xref" href="runtime-config-connection.html#GUC-SSL-CERT-FILE">ssl_cert_file</a>
et <a class="xref" href="runtime-config-connection.html#GUC-SSL-KEY-FILE">ssl_key_file</a>.
</p><p>
Sur les systèmes Unix, les droits de <code class="filename">server.key</code> doivent
interdire l'accès au groupe et au reste du monde ; cela se fait avec
la commande <code class="command">chmod 0600 server.key</code>. Il est aussi possible
de faire en sorte que le fichier ait root comme propriétaire et des droits
de lecture pour le groupe (autrement dit, des droits <code class="literal">0640</code>).
Cette configuration cible les installations où les fichiers certificat et
clé sont gérés par le système d'exploitation. L'utilisateur qui exécute le
serveur <span class="productname">PostgreSQL</span> doit être un membre du groupe
qui a accès aux fichiers certificat et clé.
</p><p>
Si le répertoire des données permet l'accès en lecture au groupe,
alors les fichiers de certificat doivent être placés hors de ce répertoire
pour se conformer aux exigences de sécurité décrites ci-dessus.
Généralement, l'accès au groupe est autorisé pour permettre à un utilisateur
non privilégié de sauvegarder la base, et dans ce cas le logiciel
de sauvegarde sera incapable de lire les certificats et retournera
probablement une erreur.
</p><p>
Si la clé privée est protégée par une phrase de passe, le serveur la
demandera et ne se lancera pas tant qu'elle n'aura pas été saisie.
Utiliser une phrase de passe par défaut empêche également la
possibilité de modifier la configuration SSL du serveur sans redémarrage.
Voir <a class="xref" href="runtime-config-connection.html#GUC-SSL-PASSPHRASE-COMMAND-SUPPORTS-RELOAD">ssl_passphrase_command_supports_reload</a>. De
plus, les clés privées protégées par phrases de passe ne peuvent
être utilisées sur Windows.
</p><p>
Le premier certificat dans <code class="filename">server.crt</code> doit être le
certificat du serveur car il doit correspondre à la clé privée du serveur.
Les certificats des autorités <span class="quote">« <span class="quote">intermédiaires</span> »</span> d'autorité
peuvent aussi être ajoutés au fichier. Le faire permet d'éviter la
nécessité d'enregistrer les certificats intermédiaires des clients, en
supposant que le certificat racine et les certificats intermédiaires ont
été créés avec les extensions <code class="literal">v3_ca</code>. (Ceci configure
la contrainte basique du certificat de <code class="literal">CA</code> à
<code class="literal">true</code>.) Ceci permet une expiration plus simple des
certificats intermédiaires.
</p><p>
Il n'est pas nécessaire d'ajouter le certificat racine dans le fichier
<code class="filename">server.crt</code>. À la place, les clients doivent avoir le
certificat racine de la chaîne de certificats du serveur.
</p></div>

### 18\.9\.2\. Configuration d'OpenSSL { id="SSL-OPENSSL-CONFIG" }

<div class="pgContent"><p>
<span class="productname">PostgreSQL</span> lit le fichier de configuration
<span class="productname">OpenSSL</span> du système. Par défaut, ce fichier
est nommé <code class="filename">openssl.cnf</code> et est situé dans le
répertoire désigné par <code class="literal">openssl version -d</code>.
Ce défaut peut être surchargé en remplissant la variable d'environnement
<code class="envar">OPENSSL_CONF</code> avec le nom du fichier de configuration
désiré.
</p><p>
<span class="productname">OpenSSL</span> supporte une large gamme d'algorithmes
de chiffrement et d'authentification de forces variables.
Bien qu'une liste des techniques de chiffrement soit spécifiée dans le
fichier de configuration d'<span class="productname">OpenSSL</span>,
vous pouvez préciser les chiffrements à utiliser par le serveur
en modifiant <a class="xref" href="runtime-config-connection.html#GUC-SSL-CIPHERS">ssl_ciphers</a> dans
<code class="filename">postgresql.conf</code>.
</p><div class="note"><h3 class="title">Note</h3><p>
Il est possible d'avoir une authentification sans le coût du chiffrement
en utilisant les chiffrements <code class="literal">NULL-SHA</code> ou
<code class="literal">NULL-MD5</code> ciphers. Cependant, un « homme
du milieu » (<span class="foreignphrase"><em class="foreignphrase">man-in-the-middle</em></span>)
pourrait lire et transmettre des communications entre client et serveur.
Pour ces raisons, les chiffrements NULL ne sont pas recommandés.
</p></div></div>

### 18\.9\.3\. Utiliser des certificats clients { id="SSL-CLIENT-CERTIFICATES" }

<div class="pgContent"><p>
Pour réclamer au client de fournir un certificat de confiance, placez les
certificats des autorités certificats racines (<acronym class="acronym">CA</acronym>) dont
vous avez confiance dans un fichier du répertoire des données, configurez le
paramètre <a class="xref" href="runtime-config-connection.html#GUC-SSL-CA-FILE">ssl_ca_file</a> dans
<code class="filename">postgresql.conf</code> au nouveau nom du fichier, et ajoutez
l'option d'authentification <code class="literal">clientcert=verify-ca</code> ou
<code class="literal">clientcert=verify-full</code> sur la ligne
<code class="literal">hostssl</code> approprié dans <code class="filename">pg_hba.conf</code>. Un
certificat sera alors réclamé du client lors du démarrage de la connexion SSL.
(Voir <a class="xref" href="libpq-ssl.html" title="32.19. Support de SSL">Section 32.19</a> pour une description sur la configuration
des certificats sur le client.)
</p><p>
Pour une entrée <code class="literal">hostssl</code> avec <code class="literal">clientcert=verify-ca
</code>, le serveur vérifiera que le certificat du client est signé par l'une
des autorités de certification de confiance. Si <code class="literal">clientcert=verify-full
</code> est spécifié, le serveur ne vérifiera pas seulement la chaîne de
certificats, mais il vérifiera également si l'utilisateur ou sa correspondance
concorde au <code class="literal">cn</code> (Common Name) du certificat fourni. Notez que
la validation de la chaîne de certificats est toujours assurée lorsque la
méthode d'authentification <code class="literal">cert</code> est utilisée
(voir <a class="xref" href="auth-cert.html" title="20.12. Authentification de certificat">Section 20.12</a>).
</p><p>
Les certificats intermédiaires chaînés jusqu'aux certificats racines existants
peuvent aussi apparaître dans le fichier <code class="filename">root.crt</code> si vous
souhaitez éviter d'avoir à les stocker sur les clients (en supposant que les
certificats racine et intermédiaires ont été créés avec les extensions
<code class="literal">v3_ca</code>). Les entrées dans la liste de révocation de
certificats (CRL) sont aussi vérifiées si le paramètre <a class="xref" href="runtime-config-connection.html#GUC-SSL-CRL-FILE">ssl_crl_file</a> ou <a class="xref" href="runtime-config-connection.html#GUC-SSL-CRL-DIR">ssl_crl_dir</a> est configuré.
</p><p>
L'option d'authentification <code class="literal">clientcert</code> est disponible
pour toutes les méthodes d'authentification, mais seulement pour les lignes
du fichier <code class="filename">pg_hba.conf</code> indiquées avec
<code class="literal">hostssl</code>.
Quand <code class="literal">clientcert</code> n'est pas
configuré,
le serveur vérifie toujours avec son fichier CA le
certificat client présenté, s'il est configuré.
</p><p>
Il y a deux approches pour forcer les utilisateurs à fournir un certificat
à la connexion.
</p><p>
La première approche fait usage de la méthode d'authentification
<code class="literal">cert</code> pour les entrées <code class="literal">hostssl</code> de
<code class="filename">pg_hba.conf</code>, afin que le certificat lui-même soit
utilisé pour l'authentification tout en fournissant la sécurité de la
connexion SSL. Voir les détails dans <a class="xref" href="auth-cert.html" title="20.12. Authentification de certificat">Section 20.12</a>.
(Il n'est pas nécessaire de spécifier explicitement d'options
<code class="literal">clientcert</code> avec la méthode d'authentification
<code class="literal">cert</code>.)
Dans ce cas, le <code class="literal">cn</code> (<span class="foreignphrase"><em class="foreignphrase">Common Name</em></span>)
dans le certificat est comparé au nom d'utilisateur ou au mappage
applicable.
</p><p>
La seconde approche combine n'importe quelle méthode d'authentification
pour les entrées <code class="literal">hostssl</code> avec la vérification des
certificats des clients, en positionnant l'option d'authentification
<code class="literal">clientcert</code> à <code class="literal">verify-ca</code>
ou <code class="literal">verify-full</code>.
La première option ne garantit que la validité du certificat,
alors que la seconde vérifie aussi que le
<code class="literal">cn</code> (<span class="foreignphrase"><em class="foreignphrase">Common Name</em></span>)
correspond au nom d'utilisateur ou au mappage applicable.
</p></div>

### 18\.9\.4\. Utilisation des fichiers serveur SSL { id="SSL-SERVER-FILES" }

<div class="pgContent"><p>
<a class="xref" href="ssl-tcp.html#SSL-FILE-USAGE" title="Tableau 18.2. Utilisation des fichiers serveur SSL">Tableau 18.2</a> résume les fichiers qui ont un lien
avec la configuration de SSL sur le serveur. (Les noms de fichiers
indiqués sont les noms par défaut. Les noms configurés
localement peuvent être différents.)
</p><div class="table" id="SSL-FILE-USAGE"><p class="title"><strong>Tableau 18.2. Utilisation des fichiers serveur SSL</strong></p><div class="table-contents"><table class="table" summary="Utilisation des fichiers serveur SSL" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Fichier</th><th>Contenu</th><th>Effet</th></tr></thead><tbody><tr><td><a class="xref" href="runtime-config-connection.html#GUC-SSL-CERT-FILE">ssl_cert_file</a> (<code class="filename">$PGDATA/server.crt</code>)</td><td>certificat du serveur</td><td>envoyé au client pour indiquer l'identité du serveur</td></tr><tr><td><a class="xref" href="runtime-config-connection.html#GUC-SSL-KEY-FILE">ssl_key_file</a> (<code class="filename">$PGDATA/server.key</code>)</td><td>clé privée du serveur</td><td>prouve que le certificat serveur est envoyé par son
 propriétaire  n'indique pas que le propriétaire du certificat est
 de confiance</td></tr><tr><td><a class="xref" href="runtime-config-connection.html#GUC-SSL-CA-FILE">ssl_ca_file</a> (<code class="filename">$PGDATA/root.crt</code>)</td><td>autorités de confiance pour les certificats</td><td>vérifie le certificat du client ; vérifie que le certificat
 du client est signé par une autorité de confiance</td></tr><tr><td><a class="xref" href="runtime-config-connection.html#GUC-SSL-CRL-FILE">ssl_crl_file</a> (<code class="filename">$PGDATA/root.crl</code>)</td><td>certificats révoqués par les autorités de confiance</td><td>le certificat du client ne doit pas être sur cette liste</td></tr></tbody></table></div></div><br class="table-break" /><p>
Le serveur lit ces fichiers lors de son démarrage et à chaque rechargement
de la configuration serveur. Sur les systèmes
<span class="systemitem">Windows</span>, ils sont également relus
chaque fois qu'un nouveau processus est démarré pour une nouvelle connexion
client.
</p><p>
Si une erreur est détectée dans ces fichiers lors du démarrage du serveur,
celui-ci refusera de démarrer. Par contre, si une erreur est détectée lors
d'un rechargement de configuration, ces fichiers seront ignorés et
l'ancienne configuration SSL continuera d'être utilisée. Sur les
systèmes <span class="systemitem">Windows</span>, si une erreur est
détectée dans ces fichiers au démarrage d'un processus backend, celui-ci ne
pourra établir une connexion SSL. Dans tous les cas, l'erreur sera rapportée
dans les journaux du serveur.
</p></div>

### 18\.9\.5\. Créer des certificats { id="SSL-CERTIFICATE-CREATION" }

<div class="pgContent"><p>
Pour créer un certificat simple auto-signé pour le serveur, valide pour 365
jours, utilisez la commande <span class="productname">OpenSSL</span> suivante, en
remplaçant <em class="replaceable"><code>dbhost.yourdomain.com</code></em> avec le nom d'hôte
du serveur 
</p><pre class="programlisting">
openssl req -new -x509 -days 365 -nodes -text -out server.crt \
  -keyout server.key -subj "/CN=<em class="replaceable"><code>dbhost.yourdomain.com</code></em>"
</pre><p>
Puis, exécutez :
</p><pre class="programlisting">
chmod og-rwx server.key
</pre><p>
car le serveur rejetera le fichier si ses droits sont plus importants. Pour
plus de détails sur la façon de créer la clé privée et le certificat de votre
serveur, référez-vous à la documentation d'<span class="productname">OpenSSL</span>.
</p><p>
Bien qu'un certificat auto-signé puisse être utilisé pour des tests, un
certificat signé par une autorité de certificats (<acronym class="acronym">CA</acronym>)
(habituellement un <acronym class="acronym">CA</acronym> racine entreprise) devrait être
utilisé en production.
</p><p>
Pour créer un certificat serveur dont l'identité peut être validé par des
clients, créez tout d'abord une demande de signature de certificat
(<acronym class="acronym">CSR</acronym>) et un fichier clés public/privé :
</p><pre class="programlisting">
openssl req -new -nodes -text -out root.csr \
  -keyout root.key -subj "/CN=<em class="replaceable"><code>root.yourdomain.com</code></em>"
chmod og-rwx root.key
</pre><p>
Puis, signez la demande avec la clé pour créer une autorité de certificat
racine (en utilisant l'emplacement du fichier de configuration
<span class="productname">OpenSSL</span> par défaut sur
<span class="productname">Linux</span>) :
</p><pre class="programlisting">
openssl x509 -req -in root.csr -text -days 3650 \
  -extfile /etc/ssl/openssl.cnf -extensions v3_ca \
  -signkey root.key -out root.crt
</pre><p>
Enfin, créez un certificat serveur signé par la nouvelle autorité de
certificat racine :
</p><pre class="programlisting">
openssl req -new -nodes -text -out server.csr \
  -keyout server.key -subj "/CN=<em class="replaceable"><code>dbhost.yourdomain.com</code></em>"
chmod og-rwx server.key

openssl x509 -req -in server.csr -text -days 365 \
  -CA root.crt -CAkey root.key -CAcreateserial \
  -out server.crt
</pre><p>
<code class="filename">server.crt</code> et <code class="filename">server.key</code> doivent
être stockés sur le serveur, et <code class="filename">root.crt</code> doit être stocké
sur le client pour que le client puisse vérifier que le certificat feuille du
serveur a été signé par son propre certificat racine de confiance.
<code class="filename">root.key</code> doit être enregistré hors ligne pour l'utiliser
pour créer les prochains certificats.
</p><p>
Il est aussi possible de créer une chaîne de confiance qui inclut les
certificats intermédiaires :
</p><pre class="programlisting">
# root
openssl req -new -nodes -text -out root.csr \
  -keyout root.key -subj "/CN=<em class="replaceable"><code>root.yourdomain.com</code></em>"
chmod og-rwx root.key
openssl x509 -req -in root.csr -text -days 3650 \
  -extfile /etc/ssl/openssl.cnf -extensions v3_ca \
  -signkey root.key -out root.crt

# intermediate
openssl req -new -nodes -text -out intermediate.csr \
  -keyout intermediate.key -subj "/CN=<em class="replaceable"><code>intermediate.yourdomain.com</code></em>"
chmod og-rwx intermediate.key
openssl x509 -req -in intermediate.csr -text -days 1825 \
  -extfile /etc/ssl/openssl.cnf -extensions v3_ca \
  -CA root.crt -CAkey root.key -CAcreateserial \
  -out intermediate.crt

# leaf
openssl req -new -nodes -text -out server.csr \
  -keyout server.key -subj "/CN=<em class="replaceable"><code>dbhost.yourdomain.com</code></em>"
chmod og-rwx server.key
openssl x509 -req -in server.csr -text -days 365 \
  -CA intermediate.crt -CAkey intermediate.key -CAcreateserial \
  -out server.crt
</pre><p>
<code class="filename">server.crt</code> et <code class="filename">intermediate.crt</code>
doivent être concaténés dans un fichier certificat et stocké sur le serveur.
<code class="filename">server.key</code> doit aussi être stocké sur le serveur.
<code class="filename">root.crt</code> doit être stocké sur le client pour que le
client puisse vérifier que le certificat feuille du serveur a été signé par
une chaîne de certificats liés au certificat racine de confiance.
<code class="filename">root.key</code> et <code class="filename">intermediate.key</code> doivent
être stockées hors ligne pour être utilisé dans la création des certificats
futurs.
</p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="encryption-options.html" title="18.8. Options de chiffrement"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 18.8. Options de chiffrement</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ssl-tcp.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="gssapi-enc.html" title="18.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI">18.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/ssl-tcp.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/runtime.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
