---
title: "34.19. Support de SSL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Support de SSL</span><div class="supported-versions">Supported Versions: <a href="../18/libpq-ssl.html">18</a> / <a href="../17/libpq-ssl.html">17</a> / <strong>16</strong> / <a href="../15/libpq-ssl.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="libpq-ldap.html" title="34.18. Recherche LDAP des paramètres de connexion"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 34.18. Recherche LDAP des paramètres de connexion</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/libpq-ssl.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-threading.html" title="34.20. Comportement des programmes threadés">34.20. Comportement des programmes threadés <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 34\.19\. Support de SSL { id="LIBPQ-SSL" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="libpq-ssl.html#LIBQ-SSL-CERTIFICATES">34.19.1. Vérification par le client du certificat serveur</a></span></dt><dt><span class="sect2"><a href="libpq-ssl.html#LIBPQ-SSL-CLIENTCERT">34.19.2. Certificats des clients</a></span></dt><dt><span class="sect2"><a href="libpq-ssl.html#LIBPQ-SSL-PROTECTION">34.19.3. Protection fournie dans les différents modes</a></span></dt><dt><span class="sect2"><a href="libpq-ssl.html#LIBPQ-SSL-FILEUSAGE">34.19.4. Utilisation des fichiers SSL</a></span></dt><dt><span class="sect2"><a href="libpq-ssl.html#LIBPQ-SSL-INITIALIZE">34.19.5. Initialisation de la bibliothèque SSL</a></span></dt></dl></div><a id="id-1.7.3.26.2" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> dispose d'un support natif des connexions
   <acronym class="acronym">SSL</acronym> pour chiffrer les connexions client/serveur en utilisant
   <acronym class="acronym">TLS</acronym> pour améliorer
   ainsi la sécurité. Voir la <a class="xref" href="ssl-tcp.html" title="19.9. Connexions TCP/IP sécurisées avec SSL">Section 19.9</a> pour des détails sur la
   fonctionnalité <acronym class="acronym">SSL</acronym> côté serveur.
  </p><p>
   <span class="application">libpq</span> lit le fichier de configuration système
   d'<span class="productname">OpenSSL</span>. Par défaut, ce fichier est nommé
   <code class="filename">openssl.cnf</code> et est placé dans le répertoire indiqué par
   <code class="literal">openssl version -d</code>. Cette valeur par défaut peut être
   surchargée en configurant la variable d'environnement
   <code class="envar">OPENSSL_CONF</code> avec le nom du fichier de configuration
   souhaité.
  </p></div>

### 34\.19\.1\. Vérification par le client du certificat serveur { id="LIBQ-SSL-CERTIFICATES" }

<div class="pgContent"><p>
    Par défaut, <span class="productname">PostgreSQL</span> ne vérifie pas le certificat
    du serveur. Cela signifie qu'il est possible de se faire passer pour le
    serveur final (par exemple en modifiant un enregistrement DNS ou en prenant
    l'adresse IP du serveur) sans que le client ne le sache.
    Pour empêcher cette usurpation (<span class="foreignphrase"><em class="foreignphrase">spoofing</em></span>),
    le client doit être capable de vérifier l'identité du serveur via une
    chaîne de confiance. Une chaîne de confiance est établie en plaçant
    sur un ordinateur le certificat racine (auto-signé) d'une autorité de
    certification (<acronym class="acronym">CA</acronym>), et sur un autre
    ordinateur un certificat feuille <span class="emphasis"><em>signé</em></span> avec
    le certificat racine. Il est aussi possible d'utiliser un certificat
    <span class="quote">« <span class="quote">intermédiaire</span> »</span> signé par le certificat racine et qui signe
    des certificats feuilles.
   </p><p>
    Pour permettre au client de vérifier l'identité du serveur, placez un
    certificat racine sur le client et un certificat feuille signé par le
    certificat racine sur le serveur. Pour permettre au serveur de vérifier
    l'identité du client, placez un certificat racine sur le serveur et un
    certificat feuille signé par le certificat racine sur le client. Un ou
    plusieurs certificats intermédiaires (habituellement stockés avec le
    certificat feuille) peuvent aussi être utilisés pour lier le certificat
    feuille au certificat racine.
   </p><p>
    Une fois qu'une chaîne de confiance a été établie, il existe deux façons
    pour le client de valider le certificat feuille envoyé par le serveur. Si
    le paramètre <code class="literal">sslmode</code> est configuré à
    <code class="literal">verify-ca</code>, libpq vérifiera qu'il peut faire confiance
    au serveur en vérifiant
    la chaîne des certificats jusqu'au certificat racine stocké sur le client.
    Si <code class="literal">sslmode</code> est configuré à
    <code class="literal">verify-full</code>, libpq va <span class="emphasis"><em>aussi</em></span>
    vérifier que le nom
    d'hôte du serveur correspond au nom stocké dans le certificat du serveur.
    La connexion SSL échouera si le certificat du serveur n'établit pas ces
    correspondances. La connexion SSL échouera si le certificat du serveur ne
    peut pas être vérifié. <code class="literal">verify-full</code> est recommandé pour
    les environnements les plus sensibles à la sécurité.
   </p><p>
    En mode <code class="literal">verify-full</code>, le nom de l'hôte est mis en
    correspondance avec le ou les attributs <code class="literal">Subject Alternative
    Name</code> (SAN) du certificat, ou avec l'attribut <code class="literal">Common
    Name</code> si aucun SAN de type <code class="literal">dNSName</code> n'est
    présent. Si le nom du certificat débute avec le caractère étoile
    (<code class="literal">*</code>), l'étoile sera traitée comme un métacaractère qui
    correspondra à tous les caractères <span class="emphasis"><em>à l'exception </em></span> du
    point. Cela signifie que le certificat ne pourra pas correspondre à des
    sous-domaines. Si la connexion se fait en utilisant une adresse IP au lieu
    d'un nom d'hôte, l'adresse IP sera vérifiée (sans faire de résolution DNS)
    avec les SAN de type <code class="literal">iPAddress</code> ou
    <code class="literal">dNSName</code>. Si aucun SAN <code class="literal">iPAddress</code> n'est
    présent et qu'aucun SAN <code class="literal">dNSName</code> correspondant n'est
    présent, l'adresse IP de l'hôte est vérifié avec l'attribut Common Name.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Pour la compatibilité avec les anciennes versions de PostgreSQL, l'adresse
     IP de l'hôte est vérifiée d'une façon différente à partir de <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc6125" target="_top">RFC 6125</a>.  L'adresse IP
     de l'hôte est toujours vérifiée avec avec les SAN
     <code class="literal">dNSName</code> ainsi qu'avec les SAN
     <code class="literal">iPAddress</code> et peut être vérifiée avec l'attribut Common
     Name si aucun SAN n'existe.
    </p></div><p>
    Pour permettre la vérification du certificat du serveur, un ou plusieurs
    certificats racines doivent être placés dans le fichier
    <code class="filename">~/.postgresql/root.crt</code> du répertoire personnel de
    l'utilisateur (sur Windows, le fichier est nommé
    <code class="filename">%APPDATA%\postgresql\root.crt</code>). Les certificats
    intermédiaires doivent aussi être ajoutés au fichier s'ils sont nécessaires
    pour lier la chaîne de certificats envoyée par le serveur aux certificats
    racines stockés sur le client.
   </p><p>
    Les entrées de la liste de révocation des certificats (CRL) sont aussi
    vérifiées si le fichier <code class="filename">~/.postgresql/root.crl</code> existe
    (<code class="filename">%APPDATA%\postgresql\root.crl</code> sur Microsoft
    Windows).
   </p><p>
    L'emplacement du certificat racine et du CRL peuvent être changés avec les
    paramètres de connexion <code class="literal">sslrootcert</code> et
    <code class="literal">sslcrl</code>, ou les variables d'environnement
    <code class="envar">PGSSLROOTCERT</code> et <code class="envar">PGSSLCRL</code>.
    <code class="literal">sslcrldir</code> ou la variable d'environnement
    <code class="envar">PGSSLCRLDIR</code> peuvent aussi être utilisées pour indiquer un
    répertoire contenant les fichiers CRL.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Par compatibilité avec les anciennes versions de
     PostgreSQL, si un certificat racine d'autorité existe, le comportement
     de <code class="literal">sslmode</code>=<code class="literal">require</code> sera identique
     à celui de <code class="literal">verify-ca</code>. Cela signifie que le
     certificat du serveur est validé par l'autorité de certification. Il ne
     faut pas se baser sur ce comportement. Les applications qui ont besoin
     d'une validation du certificat doivent toujours utiliser
     <code class="literal">verify-ca</code> ou <code class="literal">verify-full</code>.
    </p></div></div>

### 34\.19\.2\. Certificats des clients { id="LIBPQ-SSL-CLIENTCERT" }

<div class="pgContent"><p>
    Si le serveur tente de vérifier l'identité du client en réclamant le
    certificat feuille du client, <span class="application">libpq</span> enverra lse
    certificats stockés dans le fichier
    <code class="filename">~/.postgresql/postgresql.crt</code> du répertoire personnel
    de l'utilisateur. Les certificats doivent former une chaîne jusqu'au
    certificat racine de confiance du serveur. Un fichier de
    clé privé correspondant <code class="filename">~/.postgresql/postgresql.key</code>
    doit aussi être présent. Sur
    Microsoft Windows, ces fichiers sont nommés
    <code class="filename">%APPDATA%\postgresql\postgresql.crt</code> et
    <code class="filename">%APPDATA%\postgresql\postgresql.key</code>.
    L'emplacement des fichiers certificat et clé peut être surchargé par les
    paramètres de connexion <code class="literal">sslcert</code> et
    <code class="literal">sslkey</code>, ou par les variables d'environnement
    <code class="envar">PGSSLCERT</code> et <code class="envar">PGSSLKEY</code>.
   </p><p>
    Sur les systèmes Unix, les droits sur le fichier de clé privée ne doit pas
    permettre l'accès au monde et au groupe ; vous pouvez vous en assurer
    avec une commande telle que <code class="command">chmod 0600
    ~/.postgresql/postgresql.key</code>.  Il est aussi possible de rendre
    root propriétaire deu fichier et d'avoir le droit d'accès pour le groupe
    (autrement dit, les droits <code class="literal">0640</code>). Cette configuration est
    prévue pour les installations où les fichiers certificat et clé sont gérés
    par le système d'exploitation. L'utilisateur de
    <span class="application">libpq</span> devra alors devenir membre du group qui a
    accès à ces fichiers certificat et clé. (Sur Microsoft Windows, aucune
    vérification n'est effectuée sur les droits des fichiers car le répertoire
    <code class="filename">%APPDATA%\postgresql</code> est supposé sécurisé.)
   </p><p>
    Le premier certificat dans <code class="filename">postgresql.crt</code> doit être le
    certificat du client parce qu'il doit correspondre à la clé privée du
    client. Les certificats <span class="quote">« <span class="quote">intermédiaires</span> »</span> peuvent être ajoutés
    au fichier en option  --  faire ainsi permet d'éviter d'avoir à stocker les
    certificats intermédiaires sur le serveur (<a class="xref" href="runtime-config-connection.html#GUC-SSL-CA-FILE">ssl_ca_file</a>).
   </p><p>
    Le certificat et la clé doit être en format PEM ou ASN.1 DER.
   </p><p>
    La clé peut être stockée en clair dans le texte ou chiffrée avec un
    passphrase utilisant un algorithme supporté par
    <span class="productname">OpenSSL</span>, comme AES-128. Si la clé est stockée
    chiffrée, alors la passphrase doit être fournie dans l'option de
    connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSLPASSWORD">sslpassword</a>. Si une clé
    chiffrée est fournie et que l'option <code class="literal">sslpassword</code> est
    absente ou vide, une invite de saisie de mot de passe interactive par
    <span class="productname">OpenSSL</span> s'affichera avec <code class="literal">Enter PEM
    pass phrase:</code> si un TTY est présent. Les applications peuvent
    passer outre l'invite du certificat client et la gestion du paramètre
    <code class="literal">sslpassword</code> en fournissant leur propre callback pour
    la clé du mot de passe, voir <a class="xref" href="libpq-connect.html#LIBPQ-PQSETSSLKEYPASSHOOK-OPENSSL"><code class="function">PQsetSSLKeyPassHook_OpenSSL</code></a>.
   </p><p>
    Pour des instructions sur la création de certificats, voir <a class="xref" href="ssl-tcp.html#SSL-CERTIFICATE-CREATION" title="19.9.5. Créer des certificats">Section 19.9.5</a>.
   </p></div>

### 34\.19\.3\. Protection fournie dans les différents modes { id="LIBPQ-SSL-PROTECTION" }

<div class="pgContent"><p>
    Les différentes valeurs du paramètre <code class="literal">sslmode</code> fournissent
    différents niveaux de protection. SSL peut fournir une protection contre trois types d'attaques différentes :
    </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Écoute clandestine (<span class="foreignphrase"><em class="foreignphrase">eavesdropping</em></span>)</span></dt><dd><p>Si une tierce partie peut examiner le trafic réseau entre le
        client et le serveur, elle peut lire à la fois les informations de
        connexion (dont le nom de l'utilisateur et son mot de passe)
        ainsi que les données transmises <acronym class="acronym">SSL</acronym> utilise
        le chiffrement pour empêcher cela.
       </p></dd><dt><span class="term">Homme du milieu (<acronym class="acronym">MITM</acronym>,
       <span class="foreignphrase"><em class="foreignphrase">Man in the middle</em></span>)</span></dt><dd><p>Si une tierce partie peut modifier les données transitant entre
        le client et le serveur, il peut prétendre être le serveur et, du coup,
        voir et modifier les données <span class="emphasis"><em>y compris si elles sont
         chiffrées</em></span>. La tierce partie peut ensuite renvoyer les
        informations de connexion et les données au serveur d'origine, rendant
        impossible à ce dernier la détection de l'attaque. Les vecteurs habituels
        pour parvenir à ce type d'attaque sont l'empoisonnement des DNS
        (<span class="foreignphrase"><em class="foreignphrase">DNS poisoning</em></span>) et le détournement
        d'adresses (<span class="foreignphrase"><em class="foreignphrase">address hijacking</em></span>),
        où le client est dirigé vers un autre serveur
        que celui attendu. Il existe encore plusieurs autres méthodes
        pour accomplir ceci. <acronym class="acronym">SSL</acronym> utilise la vérification des
        certificats pour l'empêcher, en authentifiant le serveur auprès du
        client.
       </p></dd><dt><span class="term">Usurpation d'identité</span></dt><dd><p>Si une tierce partie peut prétendre être un client autorisé, il
        peut tout simplement accéder aux données auquel il n'a pas droit.
        Typiquement, cela peut arriver avec une gestion incorrecte des mots de
        passe. <acronym class="acronym">SSL</acronym> utilise les certificats clients pour
        empêcher ceci, en s'assurant que seuls les propriétaires de certificats
        valides peuvent accéder au serveur.
       </p></dd></dl></div><p>
   </p><p>
    Pour qu'une connexion soit sûre, l'utilisation de SSL doit être configurée
    <span class="emphasis"><em>sur le client et sur le serveur</em></span> avant que
    la connexion ne soit effective. Si elle n'est configurée que sur le serveur,
    le client pourrait envoyer des informations sensibles (comme les mots de
    passe) avant de savoir que le serveur exige une haute sécurité.
    Dans libpq, les connexions sécurisées peuvent être garanties en
    configurant le paramètre
    <code class="literal">sslmode</code> à <code class="literal">verify-full</code> ou
    <code class="literal">verify-ca</code>, et en fournissant au système un certificat
    racine à vérifier. Ceci est analogue à l'utilisation des <acronym class="acronym">URL</acronym>
    <code class="literal">https</code> pour la navigation web chiffrée.
   </p><p>
    Une fois que le serveur est authentifié, le client peut envoyer des données
    sensibles. Cela signifie que, jusqu'à ce point, le client n'a pas besoin de
    savoir si les certificats seront utilisés pour l'authentification  ne
    le spécifier que dans la configuration du serveur est donc sûr.
   </p><p>
    Toutes les options <acronym class="acronym">SSL</acronym> impliquent une charge
    supplémentaire sous forme de chiffrement et d'échange de clés.
    Il y a donc un compromis à trouver entre performance et sécurité.
    <a class="xref" href="libpq-ssl.html#LIBPQ-SSL-SSLMODE-STATEMENTS" title="Tableau 34.1. Description des modes SSL">Tableau 34.1</a> illustre les risques que les
    différentes valeurs
    de <code class="literal">sslmode</code> cherchent à protéger, et ce que cela apporte
    en sécurité et fait perdre en performances.
   </p><div class="table" id="LIBPQ-SSL-SSLMODE-STATEMENTS"><p class="title"><strong>Tableau 34.1. Description des modes SSL</strong></p><div class="table-contents"><table class="table" summary="Description des modes SSL" border="1"><colgroup><col class="col1" /><col class="col2" /><col class="col3" /><col class="col4" /></colgroup><thead><tr><th><code class="literal">sslmode</code></th><th>Protection contre l'écoute clandestine</th><th>Protection contre l'attaque <acronym class="acronym">MITM</acronym></th><th>Remarques</th></tr></thead><tbody><tr><td><code class="literal">disable</code></td><td>Non</td><td>Non</td><td>Peu m'importe la sécurité, et je ne veux pas le coût apporté
        par le chiffrement.
       </td></tr><tr><td><code class="literal">allow</code></td><td>Peut-être</td><td>Non</td><td>Peu m'importe la sécurité, mais je vais accepter le coût du
        chiffrement si le serveur insiste.
       </td></tr><tr><td><code class="literal">prefer</code></td><td>Peut-être</td><td>Non</td><td>Peu m'importe le chiffrement, mais j'accepte le coût du
        chiffrement si le serveur le supporte.
       </td></tr><tr><td><code class="literal">require</code></td><td>Oui</td><td>Non</td><td>Je veux chiffrer mes données, et j'en accepte le coût. Je fais
        confiance au réseau pour me garantir que je me connecterai toujours au
        serveur que je veux.
       </td></tr><tr><td><code class="literal">verify-ca</code></td><td>Oui</td><td>Dépend de la politique de la CA</td><td>Je veux chiffrer mes données, et j'en accepte le coût. Je veux
        être sûr que je me connecte à un serveur en qui j'ai confiance.
       </td></tr><tr><td><code class="literal">verify-full</code></td><td>Oui</td><td>Oui</td><td>Je veux chiffrer mes données, et j'en accepte le coût. Je veux
        être sûr que je me connecte à un serveur en qui j'ai confiance et que
        c'est bien celui que j'ai indiqué.
       </td></tr></tbody></table></div></div><br class="table-break" /><p>
    La différence entre <code class="literal">verify-ca</code> et <code class="literal">verify-full</code>
    dépend de la politique de la <acronym class="acronym">CA</acronym> racine. Si une
    <acronym class="acronym">CA</acronym> publique est utilisé, <code class="literal">verify-ca</code> permet
    les connexions à un serveur que <span class="emphasis"><em>quelqu'un d'autre</em></span> a pu
    enregistrer pour cette <acronym class="acronym">CA</acronym>. Dans ce cas,
    <code class="literal">verify-full</code> devrait toujours être utilisé. Si une
    <acronym class="acronym">CA</acronym> locale est utilisée, voire un certificat auto-signé,
    utiliser <code class="literal">verify-ca</code> fournit souvent suffisamment de
    protection.
   </p><p>
    La valeur par défaut pour <code class="literal">sslmode</code> est <code class="literal">prefer</code>.
    Comme l'indique la table ci-dessus, cela n'a pas de sens d'un point de vue
    de la sécurité, et ne promet, si elle possible, qu'un surcoût en terme
    de performance.
    Cette valeur est fournie par défaut uniquement pour la
    compatibilité descendante, et n'est pas recommandée pour les déploiements de
    serveurs nécessitant de la sécurité.
   </p></div>

### 34\.19\.4\. Utilisation des fichiers SSL { id="LIBPQ-SSL-FILEUSAGE" }

<div class="pgContent"><p>
    <a class="xref" href="libpq-ssl.html#LIBPQ-SSL-FILE-USAGE" title="Tableau 34.2. Utilisation des fichiers SSL libpq/client">Tableau 34.2</a> résume les fichiers liés à la
    configuration de SSL sur le client.
   </p><div class="table" id="LIBPQ-SSL-FILE-USAGE"><p class="title"><strong>Tableau 34.2. Utilisation des fichiers SSL libpq/client</strong></p><div class="table-contents"><table class="table" summary="Utilisation des fichiers SSL libpq/client" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Fichier</th><th>Contenu</th><th>Effet</th></tr></thead><tbody><tr><td><code class="filename">~/.postgresql/postgresql.crt</code></td><td>certificat client</td><td>envoyé au serveur</td></tr><tr><td><code class="filename">~/.postgresql/postgresql.key</code></td><td>clé privée du client</td><td>prouve le certificat client envoyé par l'utilisateur ;
        n'indique pas que le propriétaire du certificat est de
        confiance</td></tr><tr><td><code class="filename">~/.postgresql/root.crt</code></td><td>autorités de confiance</td><td>vérifie que le certificat du serveur est signé par une autorité
        de confiance</td></tr><tr><td><code class="filename">~/.postgresql/root.crl</code></td><td>certificats révoqués par les autorités de confiance</td><td>le certificat du serveur ne doit pas être sur cette liste</td></tr></tbody></table></div></div><br class="table-break" /></div>

### 34\.19\.5\. Initialisation de la bibliothèque SSL { id="LIBPQ-SSL-INITIALIZE" }

<div class="pgContent"><p>
    Si votre application initialise les bibliothèques <code class="literal">libssl</code>
    et/ou <code class="literal">libcrypto</code> et que <span class="application">libpq</span>
    est construit avec le support de <acronym class="acronym">SSL</acronym>, vous devez appeler
    la fonction <a class="xref" href="libpq-ssl.html#LIBPQ-PQINITOPENSSL"><code class="function">PQinitOpenSSL</code></a> pour indiquer à
    <span class="application">libpq</span> que les bibliothèques
    <code class="literal">libssl</code> et/ou <code class="literal">libcrypto</code> ont été
    initialisées par votre application, de façon à ce que
    <span class="application">libpq</span> n'initialise pas elle aussi ces
    bibliothèques. Néanmoins, ceci n'est pas nécessaire lors de l'utilisation
    d'<span class="productname">OpenSSL</span> version 1.1.0 ou supérieure, car les
    initialisations dupliquées ne sont plus problématiques.
   </p><p>
    </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQINITOPENSSL"><span class="term"><code class="function">PQinitOpenSSL</code><a id="id-1.7.3.26.9.3.1.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQINITOPENSSL" class="id_link">#</a></dt><dd><p>
        Permet aux applications de sélectionner les bibliothèques de sécurité
        à initialiser.
        </p><pre class="synopsis">
         void PQinitOpenSSL(int do_ssl, int do_crypto);
        </pre><p>
       </p><p>
        Quand <em class="parameter"><code>do_ssl</code></em> est différent de zéro,
        <span class="application">libpq</span> initialisera la bibliothèque
        <span class="productname">OpenSSL</span> avant d'ouvrir une connexion à la base
        de données. Quand <em class="parameter"><code>do_crypto</code></em> est différent de
        zéro, la bibliothèque <code class="literal">libcrypto</code> sera initialisée. Par
        défaut (si <a class="xref" href="libpq-ssl.html#LIBPQ-PQINITOPENSSL"><code class="function">PQinitOpenSSL</code></a> n'est pas appelé), les deux
        bibliothèques sont initialisées. Quand le support de SSL n'est pas
        intégré, cette fonction est présente mais ne fait rien.
       </p><p>
        Si votre application utilise et initialise soit
        <span class="productname">OpenSSL</span> soit <code class="literal">libcrypto</code>,
        vous <span class="emphasis"><em>devez</em></span> appeler cette fonction avec des zéros
        pour les paramètres appropriés avant d'ouvrir la première connexion à la
        base de données. De plus, assurez-vous que vous avez fait cette
        initialisation avant d'ouvrir une connexion à la base de données.
       </p></dd><dt id="LIBPQ-PQINITSSL"><span class="term"><code class="function">PQinitSSL</code><a id="id-1.7.3.26.9.3.1.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQINITSSL" class="id_link">#</a></dt><dd><p>
        Permet aux applications de sélectionner les bibliothèques de sécurité
        à initialiser.
        </p><pre class="synopsis">
         void PQinitSSL(int do_ssl);
        </pre><p>
       </p><p>
        Cette fonction est équivalente à
        <code class="literal">PQinitOpenSSL(do_ssl, do_ssl)</code>. C'est suffisant pour les
        applications qui initialisent à la fois <span class="productname">OpenSSL</span>
        et<code class="literal">libcrypto</code> ou aucune des deux.
       </p><p>
        <a class="xref" href="libpq-ssl.html#LIBPQ-PQINITSSL"><code class="function">PQinitSSL</code></a> est présente depuis
        <span class="productname">PostgreSQL</span> 8.0, alors que
        <a class="xref" href="libpq-ssl.html#LIBPQ-PQINITOPENSSL"><code class="function">PQinitOpenSSL</code></a> a été ajoutée dans
        <span class="productname">PostgreSQL</span> 8.4, donc
        <a class="xref" href="libpq-ssl.html#LIBPQ-PQINITSSL"><code class="function">PQinitSSL</code></a> peut être préférée pour les applications
        qui ont besoin de fonctionner avec les anciennes versions de
        <span class="application">libpq</span>.
       </p></dd></dl></div><p>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="libpq-ldap.html" title="34.18. Recherche LDAP des paramètres de connexion"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 34.18. Recherche LDAP des paramètres de connexion</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/libpq-ssl.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-threading.html" title="34.20. Comportement des programmes threadés">34.20. Comportement des programmes threadés <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/libpq-ssl.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/libpq.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
